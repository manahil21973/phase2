// Validation utilities for the application

import { ValidationError } from './types';

export const validateEmail = (email: string): boolean => {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email);
};

export const validatePassword = (password: string): boolean => {
  return password.length >= 6;
};

export const validateTaskTitle = (title: string): boolean => {
  return title.trim().length > 0 && title.length <= 255;
};

export const validateTaskDescription = (description?: string): boolean => {
  if (!description) return true; // Description is optional
  return description.length <= 1000;
};

export const validateUserName = (name: string): boolean => {
  return name.trim().length > 0 && name.length <= 100;
};

export const validateForm = (data: Record<string, any>, rules: Record<string, (value: any) => boolean>): ValidationError[] => {
  const errors: ValidationError[] = [];

  for (const field in rules) {
    const value = data[field];
    const isValid = rules[field](value);

    if (!isValid) {
      const message = getValidationMessage(field);
      errors.push({ field, message });
    }
  }

  return errors;
};

const getValidationMessage = (field: string): string => {
  const messages: Record<string, string> = {
    email: 'Please enter a valid email address',
    password: 'Password must be at least 6 characters',
    title: 'Title is required and must be 255 characters or less',
    description: 'Description must be 1000 characters or less',
    name: 'Name is required and must be 100 characters or less',
  };

  return messages[field] || `Invalid ${field} value`;
};