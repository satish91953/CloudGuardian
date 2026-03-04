import { api } from "./api";
import type { LoginRequest, RegisterRequest, AuthResponse, User } from "@/types/auth";

export const authApi = {
  login: (data: LoginRequest) =>
    api.post<AuthResponse>("/api/v1/auth/login", data),

  register: (data: RegisterRequest) =>
    api.post<User>("/api/v1/auth/register", data),

  getMe: () =>
    api.get<User>("/api/v1/auth/me"),
};

