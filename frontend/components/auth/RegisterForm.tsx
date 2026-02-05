import React, { useState } from 'react';
import Input from '../ui/Input';
import Button from '../ui/Button';
import { register } from '@/lib/services/auth';
import { useSession } from '../providers/session-context';
import { useRouter } from 'next/navigation';

interface RegisterFormData {
  email: string;
  password: string;
  name?: string;
}

const RegisterForm: React.FC = () => {
  const { signIn: updateSession } = useSession(); // Use the session context
  const router = useRouter();
  const [formData, setFormData] = useState<RegisterFormData>({ email: '', password: '', name: '' });
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [isLoading, setIsLoading] = useState(false);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));

    // Clear error when user starts typing
    if (errors[name]) {
      setErrors(prev => {
        const newErrors = { ...prev };
        delete newErrors[name];
        return newErrors;
      });
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    // Validation
    const newErrors: Record<string, string> = {};
    if (!formData.name?.trim()) {
      newErrors.name = 'Name is required';
    }

    if (!formData.email.trim()) {
      newErrors.email = 'Email is required';
    } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
      newErrors.email = 'Email is invalid';
    }

    if (!formData.password) {
      newErrors.password = 'Password is required';
    } else if (formData.password.length < 6) {
      newErrors.password = 'Password must be at least 6 characters';
    }

    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors);
      return;
    }

    setIsLoading(true);

    try {
      // Use the auth service to handle registration
      const result = await register({
        email: formData.email,
        password: formData.password,
        name: formData.name
      });

      if (result.success && result.data) {
        // Extract user and session data from the registration response
        const { user, session } = result.data;

        // Update the session context with the new user data
        updateSession(user, session.accessToken);

        // Show success message
        alert('Registration successful! Logging you in...');

        // Redirect to dashboard using Next.js router
        router.push('/dashboard');
      } else {
        // Handle error case
        if (result.error) {
          if (result.error.code === 'REGISTER_ERROR') {
            if (result.error.message.includes('already exists')) {
              setErrors({ email: 'Email already exists' });
              alert('A user with this email already exists');
            } else {
              alert(result.error.message || 'Registration failed. Please try again.');
            }
          } else {
            alert(result.error.message || 'Registration failed. Please try again.');
          }
        } else {
          alert('Registration failed. Please try again.');
        }
      }
    } catch (error: any) {
      console.error('Registration error:', error);
      alert('Registration failed. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="max-w-md w-full space-y-8">
      <div>
        <h2 className="mt-6 text-center text-3xl font-extrabold text-gray-900">
          Create your account
        </h2>
      </div>
      <form className="mt-8 space-y-6" onSubmit={handleSubmit}>
        <Input
          label="Full Name"
          name="name"
          type="text"
          value={formData.name || ''}
          onChange={handleChange}
          error={errors.name}
          required
          placeholder="John Doe"
        />

        <Input
          label="Email Address"
          name="email"
          type="email"
          value={formData.email}
          onChange={handleChange}
          error={errors.email}
          required
          placeholder="name@example.com"
        />

        <Input
          label="Password"
          name="password"
          type="password"
          value={formData.password}
          onChange={handleChange}
          error={errors.password}
          required
          placeholder="••••••••"
        />

        <div>
          <Button
            type="submit"
            variant="primary"
            size="md"
            className="w-full"
            isLoading={isLoading}
          >
            Sign up
          </Button>
        </div>

        <div className="text-center text-sm text-gray-600">
          Already have an account?{' '}
          <a href="/login" className="font-medium text-blue-600 hover:text-blue-500">
            Sign in
          </a>
        </div>
      </form>
    </div>
  );
};

export default RegisterForm;